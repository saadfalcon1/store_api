from rest_framework import serializers
from .models import Order, OrderItem
from products.serializers import ProductListSerializer


class OrderItemSerializer(serializers.ModelSerializer):
    """Serializer for order items"""
    product = ProductListSerializer(read_only=True)
    total_price = serializers.ReadOnlyField()

    class Meta:
        model = OrderItem
        fields = ['id', 'product', 'quantity', 'price', 'total_price']


class OrderSerializer(serializers.ModelSerializer):
    """Serializer for orders"""
    items = OrderItemSerializer(many=True, read_only=True)
    user_name = serializers.CharField(source='user.full_name', read_only=True)
    total_items = serializers.ReadOnlyField()

    class Meta:
        model = Order
        fields = ['id', 'user', 'user_name', 'status', 'total_amount', 'total_items',
                 'shipping_address', 'billing_address', 'phone', 'notes', 
                 'items', 'created_at', 'updated_at']
        read_only_fields = ['user', 'total_amount']


class OrderCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating orders"""
    class Meta:
        model = Order
        fields = ['shipping_address', 'billing_address', 'phone', 'notes']

    def create(self, validated_data):
        user = self.context['request'].user
        
        # Get user's cart
        try:
            cart = user.cart
            if not cart.items.exists():
                raise serializers.ValidationError("Cart is empty")
        except:
            raise serializers.ValidationError("Cart not found")

        # Calculate total amount
        total_amount = cart.total_price

        # Create order
        order = Order.objects.create(
            user=user,
            total_amount=total_amount,
            **validated_data
        )

        # Create order items from cart items
        for cart_item in cart.items.all():
            OrderItem.objects.create(
                order=order,
                product=cart_item.product,
                quantity=cart_item.quantity,
                price=cart_item.product.price
            )

        # Clear cart after order creation
        cart.items.all().delete()

        return order


class OrderStatusUpdateSerializer(serializers.ModelSerializer):
    """Serializer for updating order status (Admin only)"""
    class Meta:
        model = Order
        fields = ['status']

    def validate_status(self, value):
        if value not in dict(Order.STATUS_CHOICES):
            raise serializers.ValidationError("Invalid status")
        return value
